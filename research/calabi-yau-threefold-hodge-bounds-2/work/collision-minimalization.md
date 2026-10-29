# Controlled source Hodge transfer through clean contact

Date: 2026-10-28. Active baseline: `f74f431`. Status: a new uniform comparison through the actual clean-contact contraction, including its Cartier Picard and class-group cost; complete arguments below await separate mathematical review. In one point-contraction sector it also bounds the raw nonminimal collision divisor. The earlier residue-genus bound and full middle-Hodge inventory are used as established, without another proof audit.

## Result and exact scope

Keep the actual non-Galois cubic source of [contact-degeneration-production.md](contact-degeneration-production.md): $X$ is smooth strict projective Calabi–Yau, the quadratic normalization in the $S_3$ normal closure has reduced branch $b\in H^0(X,N^2)$, and an actual reverse companion satisfies

$$
b-s^2=d_D^3h,\qquad s|_D\ne0,\qquad h|_D\ne0.
\tag{1}
$$

Use precisely that note's **clean finite-collision scope**:

* $N$ is ample;
* $C\subset D$ is a smooth connected projective curve with generic ordinary quadruple transverse branch;
* $D$ is smooth along all of $C$;
* the local zero divisor of $s|_D$ is exactly $2C$ near every point of $C$.

Finite tangent collisions elsewhere along this normal quartic are allowed. The established result makes $D$ normal, $C$ ample Cartier on $D$, and constructs a projective crepant contraction

$$
f:X\longrightarrow Y,
\qquad \operatorname{Exc}(f)=D,
\qquad K_Y\simeq\mathcal O_Y,
\qquad Y\text{ canonical}.
\tag{2}
$$

It is a contraction of the actual original source. The target need not be smooth or rationally factorial.

Let $\nu:S\to D$ be a smooth projective resolution, and set

$$
q_D=q(S),\qquad r=\rho(X)-\rho(Y),
\qquad \delta_{\rm Cl}(Y)=\operatorname{rank}\operatorname{Cl}(Y)-\rho(Y).
\tag{3}
$$

**Theorem.** The entire source satisfies

$$
\boxed{
h^{1,1}(X)=\rho(Y)+r,\qquad
h^{2,1}(X)=ih^{2,1}(Y)+q_D,\qquad
r+q_D\le9.
}
\tag{4}
$$

In particular,

$$
\boxed{
h^{1,1}(X)+h^{2,1}(X)
\le\rho(Y)+ih^{2,1}(Y)+9,
\qquad \delta_{\rm Cl}(Y)=r-1\le8.
}
\tag{5}
$$

Except for a rational Du Val del Pezzo point fibre, the constant $9$ in this source comparison improves to $2$. If $q_D=1$, the exact cost is $r+q_D=2$.

The bounds are independent of the number and multiplicity of the raw quartic collisions, the divisor $\Sigma$ on $D$, and the nonminimal Weierstrass correction $Z_{\rm nm}$. Those data are not declared zero. Their effect on the unchanged part of the source is retained in the actual endpoint $Y$.

There is also an absolute bound for the correction in the exceptional rational point sector. If $g(C)=1$, $q(D)=0$, and the resolution $S$ is rational, then

$$
\boxed{
1\le p:=C^2=K_D^2\le9,
\qquad\deg\Delta=24p\le216,
\qquad\deg Z_{\rm nm}=2p\le18.
}
\tag{6}
$$

Here $\Delta$ is the **raw** quartic discriminant, not the minimal discriminant. In this genus-one sector the established minimal discriminant is zero, and the exact relation is $\Delta=12Z_{\rm nm}$.

## The produced contraction is the fixed input

The following classification and supporting classes are accepted from the previous note.

| Contact case | Actual supporting class | Image of $D$ |
| --- | --- | --- |
| Rational $C$, smooth rational normal scroll $D=\mathbb F_e$, $C=C_0+bF$, $p=2b-e>2$ | $N+D$ | Ruling base $\mathbf P^1$ |
| Rational $C$, the scroll case $p=2$, or the quadric cone | $N+D$ | Point |
| Rational $C$, $D=\mathbf P^2$, $C=aH$, $a\in\{1,2\}$ | $3N+2aD$ | Point |
| Elliptic $C$, $q(D)=0$, $K_D\sim-C$ | $N+2D$ | Point |
| Elliptic $C$, $q(D)=1$ | $N+D$ | Elliptic ruling base |

In the last row $D$ is already a smooth $\mathbf P^1$-bundle. Each supporting class is integral nef and big, positive on every curve not contained in $D$. Its connected semiample contraction is (2).

There is no extra fibre component outside $D$. Such a component would contain a curve on which the supporting class is zero, contradicting its strict positivity outside $D$; an isolated additional point would contradict connectedness of the fibre. In a ruling case, the image of the ruling base is finite birational onto $f(D)$, and its normalization is the stated smooth base. This retains the complete exceptional fibre, even if the image curve itself has a singular scheme structure.

The source form shows that (2) is crepant and that $Y$ is canonical. Those facts, as well as $g(C)\le1$ and the formula $N|_D=2C$, are inherited inputs here. The new step is the uniform rank and Hodge comparison for this actual $Y$.

## Relative Picard rank is measured on the whole contact surface

Every contracted curve lies in $D$, so

$$
\boxed{1\le r\le\rho(D).}
\tag{7}
$$

For completeness, restriction of Cartier classes from $X$ to the normal $D$ detects every relative numerical class. If an integral class has zero intersection with every curve of $D$, it is numerically trivial over $Y$. Relative basepoint freeness applies on smooth $X$ with $K_X=0$: the class and its negative are relatively nef, and relative bigness is automatic for a birational morphism. A positive multiple descends to $Y$. Thus the kernel of restriction modulo numerical equivalence is contained in $f^*N^1(Y)$, which proves (7). Equivalently, $N_1(X/Y)$ is spanned by images of contracted curve classes from $D$.

In a ruling case all contracted curves are the fibres of the same smooth $\mathbf P^1$-bundle. Their classes on $D$, and hence their classes on $X$, are equal. Consequently

$$
\boxed{r=1\quad\text{for either ruling contraction}.}
\tag{8}
$$

For a rational-contact point fibre, the established minimal-degree classification gives $\rho(D)\le2$. Thus

$$
\boxed{r\le2\quad\text{for a rational-contact point contraction}.}
\tag{9}
$$

The only remaining case for a possible larger rank is therefore the elliptic-contact point surface with $K_D\sim-C$ and $q(D)=0$.

## A rational resolution bounds the raw collision

Assume this remaining point case and suppose $S$ is rational. Since $C$ is ample and $K_D\cdot C=-C^2<0$, one has $H^2(D,\mathcal O_D)=0$. The Leray sequence for $\nu$ and the vanishing of $H^1(S,\mathcal O_S)$ and $H^2(S,\mathcal O_S)$ give

$$
R^1\nu_*\mathcal O_S=0.
$$

Thus $D$ has rational singularities. It is Gorenstein because it is a Cartier surface in smooth $X$, so these singularities are Du Val. Take its minimal resolution; it is crepant. With $p=C^2=K_D^2>0$,

$$
K_S^2=p,\qquad \rho(S)=10-p.
\tag{10}
$$

The latter equality is the Noether formula for a smooth rational surface. Since $\rho(S)\ge1$,

$$
\boxed{p\le9,\qquad r\le\rho(D)\le10-p\le9.}
\tag{11}
$$

This argument bounds the actual surface, rather than assuming a bounded anticanonical degree as a new premise.

In the clean normal quartic calculation, $g(C)=1$ gives $\deg\Delta=24p$. The already established minimal elliptic residue has $\Delta_{\min}=0$, while the exact Weierstrass relation is

$$
\Delta=\Delta_{\min}+12Z_{\rm nm}.
$$

Substituting (11) proves the raw bounds (6). In particular, the total number of local nonminimal Weierstrass scalings, counted with their actual multiplicities, is at most $18$. No tangent collision is removed from this count by replacing its raw discriminant with the minimal one.

## An elliptically ruled resolution forces relative rank one

Continue in the same point case but suppose $q(S)=1$. The surface $S$ is birationally ruled over a smooth elliptic curve $B_0$. The strict transform of $C$ is disjoint from the exceptional locus and equals $\nu^*C$ as a divisor. It is nef and big, with positive square.

Let $\varphi:S\to B_0$ be the ruling morphism. The map $C\to B_0$ is finite étale. It has degree one: after a finite étale base change which splits that map, a degree greater than one would give two disjoint positive-square curves on one smooth projective surface, contradicting the Hodge index theorem. Thus $C$ is a section of $\varphi$.

Write

$$
\rho(S)=2+k,
$$

where $k$ is the number of point blowups from a minimal ruled surface over $B_0$. Each blowup adds one component to a ruling fibre. Every fibre has exactly one component met by the section $C$, with multiplicity one. The other components have zero $C$-degree and are therefore $\nu$-exceptional, because $C$ is pulled back from an ample divisor on $D$. There are exactly $k$ such vertical components, counted as distinct curves.

There is also at least one horizontal $\nu$-exceptional curve. Otherwise every connected fibre of $\nu$ is contained in a fibre of $\varphi$, so the ruling descends to a morphism $D\to B_0$. Its connected Stein factorization would give $q(D)\ge1$, contrary to the present $q(D)=0$ hypothesis.

The exceptional intersection matrix of a resolution of a normal surface is negative definite. The at least $k+1$ exceptional curves just found therefore have independent numerical classes. Pullbacks of Cartier classes on $D$ are orthogonal to all of them, yielding

$$
\rho(D)\le(2+k)-(k+1)=1.
$$

Projectivity gives the opposite inequality. Hence

$$
\boxed{\rho(D)=r=1\quad\text{when }q(S)=1\text{ in the point case}.}
\tag{12}
$$

This argument includes the possible nonrational singularity of the point-contracted surface. It does not identify its arithmetic irregularity $q(D)=0$ with its geometric irregularity $q(S)=1$, and it does not omit the horizontal exceptional curve from the rank calculation.

## The complete source Hodge and class-group comparison

Apply the accepted [full crepant inventory theorem](global-hodge-inventory.md) to the actual morphism (2). There is exactly one exceptional prime. Therefore

$$
\boxed{
H^3(X,\mathbf Q)\simeq IH^3(Y,\mathbf Q)
\oplus H^1(S,\mathbf Q)(-1).
}
\tag{13}
$$

The isomorphism is one of polarizable pure Hodge structures and need not be canonical. It already includes point-centred exceptional surfaces and all their resolution geometry. The point summand is not set to zero from $q(D)=0$.

The underlying primary decomposition and its Hodge compatibility are [de Cataldo–Migliorini, *Intersection forms, topology of maps and motivic decomposition for resolutions of threefolds*, §2.3](https://arxiv.org/pdf/math/0504554), and [*Hodge-theoretic aspects of the Decomposition Theorem*, Theorem 2.8.1](https://arxiv.org/pdf/0710.2708). Their use in (13) is inherited from the inventory note.

The clean geometry gives $q_D\in\{0,1\}$. In each case the newly established bounds are

| Actual contraction case | Bound for $r$ | $q_D$ | Bound for $r+q_D$ |
| --- | ---: | ---: | ---: |
| Rational ruling | $1$ | $0$ | $1$ |
| Elliptic ruling | $1$ | $1$ | $2$ |
| Rational-contact point | $2$ | $0$ | $2$ |
| Elliptic-contact point, rational resolution | $10-p\le9$ | $0$ | $9$ |
| Elliptic-contact point, elliptically ruled resolution | $1$ | $1$ | $2$ |

Taking Hodge dimensions in (13) proves (4)–(5), except for the class-group identity, which follows directly from pushforward of Weil divisors. Every target prime has a strict transform on $X$, and the kernel of $\operatorname{Cl}(X)\to\operatorname{Cl}(Y)$ is generated by the single prime $D$. Its class is nonzero. Since $X$ is strict Calabi–Yau, $\operatorname{rank}\operatorname{Cl}(X)=\rho(X)$. Thus

$$
\operatorname{rank}\operatorname{Cl}(Y)=\rho(X)-1,
\qquad
\boxed{\delta_{\rm Cl}(Y)=r-1.}
\tag{14}
$$

This proves the claimed bound $\delta_{\rm Cl}(Y)\le8$. In particular, the uniform estimate (5) uses Cartier Picard number on the endpoint and includes the entire non-Cartier class cost; it is not merely an inequality after silently replacing $\rho(Y)$ by the larger Weil rank.

All other represented source primes remain primes on $Y$. Their classes, middle cohomology, higher-target-centre traces, and any additional branch defect are retained in the endpoint terms of (5). The comparison concerns the whole original $X$, not only the subspace generated by the selected companion.

## An actual smoothing gives a smooth endpoint comparison

If this same $Y$ is supplied as the central fibre of an actual projective canonical Calabi–Yau degeneration with smooth strict general fibre $X_\eta$, the established [central comparison theorem](rational-inventory-production.md) gives

$$
\rho(Y)\le h^{1,1}(X_\eta),\qquad
ih^{2,1}(Y)\le h^{2,1}(X_\eta).
$$

Consequently,

$$
\boxed{s(X)\le s(X_\eta)+9,}
\tag{15}
$$

with $9$ replaced by $2$ outside the rational Du Val del Pezzo point sector. This uses the same actual contraction target and degeneration. It does not produce a smoothing of every $Y$ or substitute a separately chosen deformation endpoint.

As an immediate scope consequence, the clean contact cannot occur on a source of Picard number one: its nonzero integral nef-big supporting class would be ample and could not induce the nontrivial contraction (2). The finite-collision residue theorem remains broader than this clean scope and is not excluded at Picard number one merely by that observation.

## Remaining gate

The fixed clean contraction now has a uniformly bounded full source Hodge cost, including its endpoint class-group defect. In the rational-resolution elliptic point sector, the raw nonminimal collision divisor itself has degree at most $18$. In the other clean sectors, its degree may remain unbounded, but it does not enlarge the comparison constant in (5).

The theorem does not bound $\rho(Y)+ih^{2,1}(Y)$, supply a smoothing, or bound the number of different clean contractions which may be needed in a global argument. After contraction, the target is canonical; no subsequent smooth-source contact theorem is applied to it without a new justified model.

Outside the clean scope, the retained normal-gradient and section-evaluation defects $Z_d,Z_s$ can still prevent the construction of an ample Cartier curve on a normal companion. The earlier inequality $3Z_s+6Z_d\le\Delta$ does not turn them into a bounded correction, and this note does not remove them. Nonample half-branch classes, higher companion multiplicity, and the complete incidence inventory remain separate gates.

The new mechanism is therefore a direct source comparison through the already produced projective contraction, with one genuinely bounded raw-collision sector. It is not a universal minimalization of the quadratic normal closure, and the unrestricted Hodge-bound proposition remains unresolved.
