# Two failed repairs of node-polarization transport

Date: 2026-10-28. Starting state: `54d1800`. Status: a failed production attempt, with the precise sheaf-transport obstruction proved below and the scope of the tilting input recorded. No controlled replacement polarization, detector-order bound, or circuit-rank bound was produced.

The actual target changes in [node-circuit-production.md](node-circuit-production.md) do not preserve the old minimum polarization. This batch tested two possible repairs: carrying that polarization as a rank-one reflexive sheaf through the node smoothing, and obtaining uniformly small global detecting divisors from local tilting generators. Neither repair supplies the required transport.

## A reflexive sheaf cannot hide a nonzero node degree

Let $F:X\to Z$ be a projective small resolution of a nodal threefold, and let $C\simeq\mathbb P^1$ be the exceptional curve over a node $p$. Let $L$ be a line bundle on $X$, and put

$$
d=L\cdot C.
$$

On $Z\setminus\{p\}$ near $p$, the pushforward of $L$ is a line bundle. Its rank-one reflexive extension across $p$ will be denoted by $M$.

**Proposition.** Suppose $\mathcal Z\to\Delta$ smooths the node, and $\mathcal M$ is a coherent sheaf flat over $\Delta$ whose special fibre agrees with $M$ near the punctured node and whose general fibre is rank-one torsion-free. Then $d=0$.

Thus if $d\ne0$, $M$ cannot be carried through the smoothing by such a sheaf family. The obstruction remains after finite base change. Allowing isolated or higher-codimension singularities in the general rank-one sheaf does not remove it.

**Proof.** Take a sufficiently small resolved node neighbourhood $U$ and its boundary $K$. The space $U$ retracts onto $C$, and $K$ is the ordinary node link. Poincaré–Lefschetz duality and the pair sequence give

$$
H^2(U,K;\mathbb Z)=H_4(U;\mathbb Z)=0,
\qquad
H^3(U,K;\mathbb Z)=H_3(U;\mathbb Z)=0.
$$

Consequently restriction is an isomorphism

$$
H^2(U,\mathbb Z)\xrightarrow{\sim}H^2(K,\mathbb Z)\simeq\mathbb Z.
\tag{1}
$$

Under this identification, $c_1(L|_K)$ is the integer $d$.

The central sheaf is locally free on a collar of $K$. Flatness over the base and the local criterion for freeness make $\mathcal M$ locally free on a neighbourhood of this collar after shrinking the base. The boundary family is topologically trivial. Hence its first Chern class is constant under the boundary identifications and remains $d$ on the boundary of the nearby Milnor fibre $M_t$.

On the smooth nearby threefold, a rank-one torsion-free sheaf has a line bundle as its reflexive hull. This hull agrees with $\mathcal M_t$ on the collar, where the latter is already locally free. Its restriction to $M_t$ therefore extends the same boundary first Chern class.

But the Milnor fibre of a three-dimensional ordinary double point retracts onto $S^3$, so

$$
H^2(M_t,\mathbb Z)=0.
\tag{2}
$$

For instance, the smooth quadric $\sum_{j=1}^{4}z_j^2=t>0$ identifies with the cotangent bundle of $S^3$: writing $z=x+iy$ gives $x\cdot y=0$ and $|x|^2=t+|y|^2$. Its Milnor representative has the same deformation retraction. Thus every line bundle on $M_t$ has zero first Chern class on the boundary. Comparison with (1) forces $d=0$.

Finite base change leaves the nonzero Milnor fibres and this boundary argument unchanged. ∎

The same argument applies to the determinant of a flat family of higher-rank torsion-free sheaves, provided its special determinant has the stated boundary class. In particular, taking a positive tensor power or a direct sum of positive copies of $L$ does not cancel a nonzero node degree. A higher-rank construction could only help after its determinant degrees have actually been cancelled; the argument does not produce that cancellation.

## Application to the old minimum

Suppose the original model is $f:X\to Y$ with minimum $H=f^*A$, where $A$ is ample Cartier. If a further small target change contracts a curve $\Gamma\subset X$ not contracted by $f$, then

$$
H\cdot\Gamma>0.
$$

When the corresponding singularity of the new target is a node which is to be smoothed, the proposition excludes not only descent of $H$ as a Cartier polarization but also the proposed rank-one-reflexive-sheaf workaround. The remote two-curve construction has precisely this feature: the old $H$ has positive degree on both added curves.

A new class annihilating the smoothed exceptional curves is therefore necessary for this transport method. Vanishing of those degrees is only a necessary condition; no global sheaf deformation or polarization extension is inferred from it. Minimum volume gives a lower bound for the cube of a new integral nef-big support, not an upper bound for its cost relative to $H$.

## Local tilting generators do not supply global degree-one divisors

The tested primary source is [Van den Bergh, *Three-dimensional flops and non-commutative rings*, arXiv:math/0207170v1](https://arxiv.org/pdf/math/0207170v1).

Its **Theorem B** explicitly adds the hypothesis that the base is the spectrum of a complete local algebra before identifying the Picard group of the resolution with $\mathbb Z^n$ by exceptional-curve degrees. The line bundles with degree vectors $e_i$ are produced in that setting; see [PDF p. 3](https://arxiv.org/pdf/math/0207170v1#page=3) and §3.4. The rank-one summand for a node in the subsequent local classification does not remove the complete-local hypothesis.

The construction for an affine base in **Proposition 3.2.5** instead starts with an already available ample globally generated line bundle $\mathcal L$ and forms

$$
0\longrightarrow\mathcal O^{r-1}
\longrightarrow\mathcal P_0
\longrightarrow\mathcal L\longrightarrow0;
$$

see [PDF p. 8](https://arxiv.org/pdf/math/0207170v1#page=8). Hence $\det\mathcal P_0=\mathcal L$. Its determinant degrees are the input degrees, not new smaller ones. This theorem does not prove that $e_i$ or $2e_i$ belongs to the global degree lattice, and supplies no bound for the twist of the input line bundle by the selected polarization.

The distinction matters because [node-divisor-production.md](node-divisor-production.md) identifies the actual global obstruction:

$$
\Lambda^{\mathrm{sat}}/\Lambda
\simeq\ker[\operatorname{Br}'(Y)\to\operatorname{Br}'(X)].
$$

Every class in this kernel restricts to zero on the smooth locus, where the contraction is an isomorphism, and therefore to zero in the function field. Function-field period–index bounds see the zero class and do not bound the order of this global kernel. This observation does not rule out a different scheme-level theorem controlling it.

## Batch conclusion

The rank-one sheaf repair fails for every nonzero degree on a smoothed node, by a local topological obstruction. The tilting repair does not turn completed-local degree-one bundles into global integral detectors or bounded twists. Neither argument supplies a controlled new projective target, a bounded replacement-polarization cost, or a rank bound from the attained minimum and $c_2H$.

The outstanding requirement remains an actual construction of a new integral nef support with controlled numerical cost, or another geometric operation controlling the node configuration. The previous two-sided nef-window estimate is not restated as a new result. This attempt is frozen with no additional production claim.
