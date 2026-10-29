# Central intersection cohomology survives a crepant Calabi–Yau degeneration

Date: 2026-10-28. Starting state: 8620a6a. Status: a new comparison for an actual canonical Calabi–Yau degeneration, with the semistable construction and weight-spectral argument below; pending separate mathematical review. It compares the central middle intersection Hodge number with the smooth endpoint. It does not bound the rational exceptional-prime count, the class-group defect, or the primitive endpoint uniformly.

## Result

Let
$$
\pi:\mathcal Y\longrightarrow(C,0)
$$
be an actual projective degeneration over a smooth complex curve germ, smooth away from $0$, with normal irreducible reduced Gorenstein canonical central fibre $Y$ and smooth strict Calabi–Yau general fibre $B$. Suppose $Y$ admits a projective crepant resolution
$$
f:X\longrightarrow Y
$$
with $X$ smooth strict projective Calabi–Yau. No smoothness of $\mathcal Y$, isolated-singularity hypothesis on $Y$, or smallness of $f$ is imposed.

**Theorem.** After a finite base change, there is a noncanonical injection of rational polarizable pure Hodge structures
$$
\boxed{
IH^3(Y,\mathbf Q)
\lhook\joinrel\longrightarrow
\operatorname{Gr}_3^W H^3_{\rm lim}(B,\mathbf Q).
}
\tag{1}
$$
Consequently,
$$
\boxed{ih^{2,1}(Y)\le h^{2,1}(B).}
\tag{2}
$$

The argument uses a distinguished component of an actual semistable model, the strict Calabi–Yau condition, and the accepted exceptional-support decomposition. It is not an invocation of a general intersection-Hodge semicontinuity theorem.

There is also Cartier Picard specialization
$$
\boxed{\rho(Y)\le h^{1,1}(B).}
\tag{3}
$$
For the exceptional primes of $f$, write
$$
t=\#\operatorname{ExcDiv}(f),\qquad
Q=\sum_Eq_{\rm geom}(E),\qquad
\delta=\operatorname{def}_{\rm Cl}(Y).
$$
Combining (2)–(3) with the accepted [full inventory identity](global-hodge-inventory.md) gives the direct comparison
$$
\boxed{
\begin{aligned}
h^{1,1}(X)&\le h^{1,1}(B)+\delta+t,\\
h^{2,1}(X)&\le h^{2,1}(B)+Q,\\
s(X)&\le s(B)+\delta+\sum_E\bigl(1+q_{\rm geom}(E)\bigr).
\end{aligned}
}
\tag{4}
$$

If all exceptional primes are rational, $Q=0$. In that sector the source middle Hodge number is bounded directly by the endpoint's, and the entire remaining cost in (4) is $\delta+t$. No assertion bounds that cost here.

## A semistable model with a distinguished component

Projective semistable reduction over a characteristic-zero curve gives, after finite base change, a projective model
$$
\mathcal V\longrightarrow(C',0)
$$
with smooth total space and reduced simple-normal-crossing central divisor
$$
\mathcal V_0=V\cup\bigcup_{i\ne0}V_i.
\tag{5}
$$
The modification may be taken to be an isomorphism over the locus where the original morphism is smooth. This is the projective semistable-reduction construction of [Kempf–Knudsen–Mumford–Saint-Donat, *Toroidal Embeddings I*, Chapter II](https://link.springer.com/book/10.1007/BFb0070318).

There is one distinguished component $V$ mapping birationally to $Y$. To see why base change does not replace it by a nontrivial cover, work at the generic point of the reduced central fibre. The original family is smooth there, and its base parameter cuts out the fibre with multiplicity one. After the ramified curve base change, this open part of the new central fibre still has the same residue field $\mathbf C(Y)$. Its closure and subsequent strict transforms give $V$.

Write $g:V\to Y$ for the resulting projective resolution and put $U=Y_{\rm reg}$. Flatness and smoothness of the central fibre at each point of $U$ make the original family smooth near $U$. Hence the semistable construction can preserve that locus. Thus
$$
g^{-1}(U)\simeq U,
\qquad
V\cap V_i\text{ lies over }Y\setminus U\quad(i\ne0).
\tag{6}
$$
In particular every irreducible double surface on $V$ is $g$-exceptional. The other components of (5), their multiplicities before semistable reduction, and their cohomology are not discarded. The proof below puts zero in their summands and verifies that this gives surviving classes.

Finite base change changes monodromy to a power but leaves the smooth fibre's Hodge numbers unchanged. The semistable modification is an isomorphism over the punctured base, so it likewise preserves the nearby smooth fibres.

## The exceptional kernel on the distinguished resolution

Define the pure Hodge substructure
$$
K=\ker\bigl(H^3(V,\mathbf Q)\longrightarrow H^3(U,\mathbf Q)\bigr).
\tag{7}
$$
We need the exact identification
$$
\boxed{H^3(V)/K\simeq IH^3(Y).}
\tag{8}
$$

Here $V$ is not presumed crepant. The accepted crepant identity and smooth birational cancellation nevertheless give (8), as follows.

Every prime divisor represented on $X$ is represented on $V$. This is immediate for divisors dominating divisors of $Y$. For an $f$-exceptional prime, its discrepancy over $Y$ is zero. If that valuation were exceptional over the smooth $V$, its discrepancy over $V$ would be positive. Since $Y$ is canonical, the effective discrepancy divisor of $g$ would then make its discrepancy over $Y$ positive as well, a contradiction.

Let $\mathcal N$ denote the prime divisors represented on $V$ but not on $X$. Applying [smooth birational cancellation](decomposition-support-hodge.md) in both directions, whose normal targets are now smooth, gives
$$
H^3(V)\simeq H^3(X)
\oplus\bigoplus_{E\in\mathcal N}H^1(\widetilde E)(-1).
\tag{9}
$$
The two split injections there become an isomorphism because their source and target reverse under the second application. The crepant inventory formula on $X\to Y$ therefore implies
$$
\dim H^3(V)-\dim IH^3(Y)
=\sum_{E\in\operatorname{ExcDiv}(g)}\dim H^1(\widetilde E).
\tag{10}
$$

The [support lemma](decomposition-support-hodge.md#the-support-lemma) says that $K$ is a quotient of the direct sum on the right, with its Tate twist. On the other hand, the Hodge-compatible decomposition theorem for $g$ gives a complementary summand $R\subset H^3(V)$ to $IH^3(Y)$, supported over $Y\setminus U$; hence $R\subset K$. Equation (10) forces $R=K$ as subspaces for that decomposition and proves (8). This uses the already established inventory and support statements, rather than a new assertion that the second cohomology of an exceptional surface injects into the source.

The smooth $V$ is birational to the strict Calabi–Yau $X$. Thus $H^1(V)=0$, and Poincaré duality gives $H^5(V)=0$. Every class in $H^3(V)$ is consequently primitive for an ample polarization. The middle Poincaré form
$$
\langle a,b\rangle_V=\int_Va\smile b
$$
polarizes the whole weight-three Hodge structure, up to its conventional sign. Its restriction to any Hodge substructure, including $K$, is nondegenerate. Therefore
$$
I=K^\perp\subset H^3(V)
\quad\text{satisfies}\quad
\boxed{I\simeq IH^3(Y),\qquad I\cap K=0.}
\tag{11}
$$
This orthogonal realization is what will survive the weight spectral sequence.

## Restriction to every double surface vanishes

Let $j:D\hookrightarrow V$ be one of the smooth double surfaces in (6). Since it lies in $V\setminus U$, its Gysin image satisfies
$$
j_*H^1(D)(-1)\subset K.
\tag{12}
$$
For $a\in I$ and $b\in H^1(D)$, restriction and Gysin are adjoint:
$$
\int_Dj^*a\smile b
=\int_Va\smile j_*b=0.
$$
The Poincaré pairing $H^3(D)\times H^1(D)\to\mathbf Q$ is nondegenerate. It follows that
$$
\boxed{j^*I=0\subset H^3(D).}
\tag{13}
$$
This verifies the outgoing restriction condition using the actual double surfaces of the chosen model. Their genera and number need not be bounded.

## Survival in the weight-three row

For (5), let $\mathcal V_0^{[r]}$ denote the disjoint union of all $r$-fold intersections of central components. The weight spectral sequence of the projective semistable degeneration has restriction and Gysin differentials and degenerates at $E_2$. We use the indexing
$$
E_2^{p,q}=\operatorname{Gr}_q^W H^{p+q}_{\rm lim}(B).
$$
These are the classical semistable limit-Hodge results of [Steenbrink, *Limits of Hodge structures*](https://doi.org/10.1007/BF01403146). An explicit indexing and the restriction/Gysin description are recorded in [Lee, *Semistable degenerations of Calabi–Yau manifolds and mirror P=W conjectures*, §2.2, Theorem 2.7](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/semistable-degenerations-of-calabiyau-manifolds-and-mirror-pw-conjectures/9A7E93052B2CB9C09A02C48DACF2620D).

The entire part of the weight-three row relevant to $E_2^{0,3}$ is
$$
H^1(\mathcal V_0^{[2]})(-1)
\xrightarrow{d_1}
H^3(\mathcal V_0^{[1]})
\oplus H^1(\mathcal V_0^{[3]})(-1)
\xrightarrow{d_1}
H^3(\mathcal V_0^{[2]}).
\tag{14}
$$
The possible further terms vanish by dimension. Embed $I$ in the $H^3(V)$ component of the middle term of (14), putting zero in every other component and in the triple-intersection term.

Equation (13) says that its outgoing differential vanishes. For the incoming differential, projection to $H^3(V)$ is a signed sum of the Gysin maps (12), so that projection has image in $K$. Since $I\cap K=0$, no nonzero vector of $I$ can be an incoming boundary. Thus
$$
\boxed{I\lhook\joinrel\longrightarrow E_2^{0,3}.}
\tag{15}
$$
All the maps respect the pure Hodge structures on this row. Its $E_2$ degeneration identifies the target with $\operatorname{Gr}_3^W H^3_{\rm lim}(B)$, proving (1).

The limit Hodge filtration has the same graded dimensions as the nearby smooth fibre. Strictness with respect to the weight and Hodge filtrations gives
$$
\begin{aligned}
ih^{2,1}(Y)
&\le\dim\operatorname{Gr}_F^2\operatorname{Gr}_3^W H^3_{\rm lim}(B)\\
&\le\dim\operatorname{Gr}_F^2 H^3_{\rm lim}(B)
=h^{2,1}(B).
\end{aligned}
\tag{16}
$$
This proves (2). The comparison is with a pure weight piece of the limit, not an asserted Hodge-structure injection into the pure cohomology of an arbitrarily chosen smooth fibre.

## Cartier specialization and the source comparison

Rational singularities and the crepant resolution imply
$$
H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0.
$$
A line bundle on $Y$ therefore extends uniquely through the formal thickenings of the fibre. Projectivity realizes the extension after the usual localization of the base. A finite collection of line bundles giving a basis of $\operatorname{Pic}(Y)\otimes\mathbf Q$ can be extended together.

Their generic rational classes stay independent. Indeed, if an integral combination becomes torsion on the geometric generic fibre, take a power and finite base change trivializing it there. On the resulting normal total space it is represented by a vertical divisor. There is only one reduced central prime divisor, and it is principal, cut out by the base parameter. The central restriction of that line bundle is therefore trivial. This proves injectivity on rational Picard classes and (3). It is the same Cartier-specialization mechanism used in [the relative-rank argument](singular-polarization-comparison.md#relative-rank-and-location-of-the-denominator); no descent of every endpoint line bundle to the original $Y$ is required.

The exact source identities are
$$
h^{1,1}(X)=\rho(Y)+\delta+t,
\qquad
h^{2,1}(X)=ih^{2,1}(Y)+Q.
\tag{17}
$$
Substituting (2)–(3) proves (4). These inequalities apply to the actual canonical central fibre furnished by [the primitive-endpoint construction](gross-primitive-endpoint-production.md), after its stated source flops and algebraic replacement. They do not identify that central fibre with a separately chosen Wilson endpoint.

## What is still unbounded

The new comparison removes the need to leave the central $IH^{2,1}$ unrelated to the smooth endpoint in this crepant Calabi–Yau setting. It uses no minimum-volume bound and no accumulation of constants along a transition chain.

The remaining terms in (4) are genuine source divisors and non-Cartier classes. The count $\delta+t$ is not bounded by the semistable argument. Rational exceptional surfaces have $q_{\rm geom}=0$ and can still contribute one class each in degree two. For nonrational primes, the term $Q$ remains an actual source middle-Hodge contribution and has not been bounded by the endpoint's Hodge number here. Neither surface $b_2$ nor arithmetic $h^1(\mathcal O_E)$ is substituted for it.

Consequently (4) is a direct endpoint-and-inventory comparison, not an absolute Hodge bound. A uniform bound for the produced primitive endpoint and the remaining inventory, or a geometric mechanism reducing that inventory, is still needed. The general rational-singularity frontier-Hodge theorem alone would not provide (1); the distinguished semistable component and the exceptional orthogonality in (11)–(15) are the additional ingredients proved above.
