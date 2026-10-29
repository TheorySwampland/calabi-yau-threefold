# The middle-Hodge cost of the full crepant divisor inventory

Date: 2026-10-28. Starting state: `f2a94a1`. Status: a direct refinement of the existing crepant-resolution decomposition, identifying its point-supported middle term and the remaining rational inventory. The deductions below await separate mathematical review. No minimum-volume bound is used. The rational exceptional-prime count, endpoint class-group defect, and unrestricted Hodge bound remain open.

## Result

Let $F:X\to Z$ be a projective crepant resolution of a normal projective canonical Gorenstein threefold, where $X$ is smooth strict Calabi–Yau. For every exceptional prime divisor $E$, let $\widetilde E$ be a smooth projective resolution of its normalization and put

$$
q_{\rm geom}(E)=h^1(\widetilde E,\mathcal O_{\widetilde E}).
\tag{1}
$$

This is a birational invariant of the divisorial function field. It need not equal $h^1(E,\mathcal O_E)$ when $E$ is singular or nonnormal.

**Theorem.** There is an isomorphism of rational polarizable pure Hodge structures

$$
\boxed{
H^3(X,\mathbf Q)
\simeq IH^3(Z,\mathbf Q)
\oplus\bigoplus_{E\in\operatorname{ExcDiv}(F)}
H^1(\widetilde E,\mathbf Q)(-1).
}
\tag{2}
$$

In particular,

$$
\boxed{
h^{2,1}(X)=ih^{2,1}(Z)
+\sum_{E\in\operatorname{ExcDiv}(F)}q_{\rm geom}(E).
}
\tag{3}
$$

The sum includes point-centred exceptional primes. For a curve-centred prime, its summand is the already retained genus of its normalized Stein base. The point contribution in (2) requires neither a primitive contraction nor smooth, normal, or disjoint exceptional surfaces.

Every exceptional prime is birationally ruled. Consequently $q_{\rm geom}(E)=0$ is equivalent to rationality of its smooth projective model. If $t_{\rm rat}$ counts these rational exceptional primes, of either centre dimension, then

$$
\boxed{
\#\{E:q_{\rm geom}(E)>0\}
\le h^{2,1}(X)-ih^{2,1}(Z).
}
\tag{4}
$$

For the actual Wilson endpoint, where $\rho(Z)\le13$, define

$$
R_{\rm rat}(F)
=\operatorname{def}_{\rm Cl}(Z)+t_{\rm rat}.
\tag{5}
$$

The exact degree-two inventory and (3) give

$$
\boxed{
h^{1,1}(X)
\le13+R_{\rm rat}(F)
+h^{2,1}(X)-ih^{2,1}(Z).
}
\tag{6}
$$

Thus every nonrational exceptional surface has an actual additive middle-Hodge cost, including a surface contracted to a point. The remaining inventory in (5) consists precisely of rational surfaces and the endpoint's non-Cartier divisor classes.

## Identifying the point-supported term

The established [crepant charge decomposition](wilson-contraction-charge.md) gives

$$
H^3(X)
\simeq IH^3(Z)
\oplus\bigoplus_{E\to C}H^1(C_E)(-1)
\oplus P,
\tag{7}
$$

where $C_E$ is the smooth normalized Stein base and $P$ is supported at finitely many points. Its curve terms retain the permutation monodromy of the generic ADE components. The new step is to identify $P$ without a regularity hypothesis on the point fibres.

Let $p$ be one of the zero-dimensional strata and let $T_p=(F^{-1}(p))_{\rm red}$. A projective birational map from a smooth threefold has perverse direct-image degrees only $-1,0,1$. The nonzero shifted terms have point support; the full-support and curve-supported intersection complexes lie in perverse degree zero. This is the threefold decomposition used in (7).

At $p$, a positive-dimensional strict-support intersection complex has zero degree-zero stalk. Indeed, a nonzero degree-zero stalk would give a quotient perverse sheaf supported at $p$, contrary to the intermediate-extension property. The point terms shifted by $1$ or $-1$ also have no degree-zero stalk. Proper base change therefore identifies the unshifted point summand with

$$
\boxed{P_p\simeq H^3(T_p,\mathbf Q).}
\tag{8}
$$

The Hodge-compatible projective decomposition makes $P_p$ pure of weight three and embeds it as a direct summand of $H^3(X)$. Summing gives $P=\bigoplus_pH^3(T_p)$.

For an isolated point fibre this purity and the corresponding nondegenerate intersection form are [de Cataldo–Migliorini, *Intersection forms, topology of maps and motivic decomposition for resolutions of threefolds*, Theorem 2.3.4(e) and Corollary 2.3.6](https://arxiv.org/pdf/math/0504554v1#page=10). Their Remark 2.3.7 discusses simultaneous curve contributions. The stalk argument above keeps points on the singular curves as well, so an enhancement point is not discarded from (8). Hodge compatibility is supplied by [de Cataldo–Migliorini, *Hodge-theoretic aspects of the Decomposition Theorem*, Theorem 2.8.1](https://arxiv.org/pdf/0710.2708v1).

## Resolving the fibre components preserves exactly the relevant weight

Let $E_1,\ldots,E_s$ be the two-dimensional components of $T_p$. They are exactly the exceptional primes mapping to $p$. One-dimensional components of the fibre have no third cohomology and contribute no weight-three term in the argument below.

A proper simplicial resolution of the union, or the closed-cover spectral sequence followed by normalization of its surface terms, gives

$$
\boxed{
\operatorname{Gr}_3^W H^3(T_p,\mathbf Q)
\simeq
\bigoplus_{i=1}^s H^3(\widetilde E_i,\mathbf Q).
}
\tag{9}
$$

Here is why lower-dimensional gluing does not change this equality. Intersections of distinct surface components, their conductor loci, and the exceptional loci of their surface resolutions have dimension at most one. Their cohomology in degrees at most two has weights at most two. In total degree three these terms cannot contribute to weight three, nor can a differential from a pure weight-three surface term land in them. Resolving a normal surface at its isolated singularities preserves third cohomology; equivalently, its surface-resolution point summands occur in degree two. Normalization along a conductor curve can change lower-weight third cohomology, which is precisely removed by $\operatorname{Gr}_3^W$.

This is the standard proper-resolution weight argument of [Deligne, *Théorie de Hodge III*, §8](https://www.numdam.org/item/PMIHES_1974__44__5_0/). In the isolated-fibre setting the direct-sum conclusion for the surface components is also stated immediately after de Cataldo–Migliorini's Corollary 2.3.6 cited above.

Equation (8) says that $H^3(T_p)$ is already pure of weight three. Thus (9) identifies the whole group, rather than just one of its graded pieces. Hard Lefschetz on the smooth projective surface $\widetilde E_i$ gives

$$
H^3(\widetilde E_i,\mathbf Q)
\simeq H^1(\widetilde E_i,\mathbf Q)(-1).
$$

Combining these statements proves

$$
\boxed{
P\simeq
\bigoplus_{E\to p}H^1(\widetilde E,\mathbf Q)(-1).
}
\tag{10}
$$

For a curve-centred prime, the normalized generic fibre is rational, and a smooth model of $E$ is birationally ruled over $C_E$. Hence $H^1(\widetilde E)\simeq H^1(C_E)$. Substituting (10) into (7) proves (2)–(3).

The direct-sum isomorphisms need not be canonical. Their dimensions and the summands' isomorphism classes as polarizable Hodge structures are sufficient for every displayed count.

## Why the remaining zero-irregularity surfaces are rational

Apply the [individual exposure theorem](global-configuration-production.md) to an arbitrary exceptional prime $E$. It supplies smooth flops over $Z$ followed by a primitive contraction of its strict transform $E'$ to a point or a curve. The surfaces $E$ and $E'$ are birational, so it is enough to determine the birational type of $E'$.

For the primitive contraction, $-E'$ is relatively ample and adjunction gives

$$
\omega_{E'}\simeq\mathcal O_{E'}(E').
\tag{11}
$$

If the image is a point, the inverse of this dualizing line bundle is ample. Let $\nu:\overline E'\to E'$ be the normalization. Its effective conductor divisor $B$ satisfies, in codimension one,

$$
K_{\overline E'}+B=\nu^*K_{E'}.
$$

A pluricanonical form on a smooth resolution of $\overline E'$ restricts to a section of its reflexive pluricanonical sheaf. That sheaf injects into the negative line bundle $\nu^*\omega_{E'}^{\otimes m}$ after adding the effective conductor. It has no nonzero global section for $m>0$. The smooth surface therefore has Kodaira dimension $-\infty$.

If the image is a curve, the same adjunction and conductor relation on a general normalized fibre gives negative canonical degree. Its geometric genus is zero. After the Stein factorization, the generic fibre is a genus-zero curve over the function field of a complex curve; Tsen's theorem makes it rational. Thus this case is birationally ruled as well.

The classification of smooth projective surfaces of Kodaira dimension $-\infty$ identifies their minimal models as ruled surfaces; their base genus equals their irregularity. See [Beauville, *Algebraic surfaces*, July 2020 lectures, pp. 26 and 31](https://math.univ-cotedazur.fr/~beauvill/conf/Shanghai.pdf#page=26). Consequently $q_{\rm geom}(E)=0$ means that $E$ has a rational smooth model. This uses no universal smooth-centre or classical conic-bundle classification for primitive type III.

## Exact rational remainder

Put

$$
Q(F)=\sum_Eq_{\rm geom}(E)
=h^{2,1}(X)-ih^{2,1}(Z).
$$

Every nonrational exceptional prime contributes at least one to $Q(F)$, proving (4). Retaining the exact divisor-class formula gives

$$
\begin{aligned}
h^{1,1}(X)-h^{2,1}(X)
={}&\rho(Z)+\operatorname{def}_{\rm Cl}(Z)-ih^{2,1}(Z)
\\
&+t_{\rm rat}
+\sum_{q_{\rm geom}(E)>0}\bigl(1-q_{\rm geom}(E)\bigr).
\end{aligned}
\tag{12}
$$

The last sum is nonpositive, proving (6). In the earlier notation, the unspecified point term is now exactly

$$
\boxed{h^{2,1}(P)=\sum_{E\to p}q_{\rm geom}(E).}
\tag{13}
$$

For example, if the source is rigid, then $ih^{2,1}(Z)=0$ and every exceptional prime is rational. More generally, if the source middle Hodge number is at most $H$, at most $H$ exceptional primes can be nonrational, with the sum of their geometric irregularities also at most $H$.

No injection of $H^2(E)$ into ambient cohomology is being used. The exceptional surfaces may contain many curve classes, and the present argument does not bound their second Betti numbers. Nor can the arithmetic irregularity in the directed-flop budget be substituted for (1): nonnormal conductor data can affect $h^1(E,\mathcal O_E)$ while the geometric irregularity of a smooth model remains zero.

The unpaid count in (5) is still essential. The noncompact quotient construction in [the earlier charge note](wilson-contraction-charge.md#one-noncompact-construction-with-arbitrary-point-charge) has arbitrarily many rational point-exceptional surfaces and zero middle cohomology. It does not give a compact Calabi–Yau counterexample, but it shows why no local point-fibre argument can replace global control of that rational inventory.

The direct result of this note is the complete middle-Hodge accounting and removal of all nonrational primes from the residual count. An absolute bound still needs control of the rational primes and class-group defect, together with the endpoint's middle cohomology, or an actual bounded endpoint construction. The new general canonical-degeneration comparison can be used once such a degeneration is produced; it does not make the remaining terms in (12) uniformly bounded.
