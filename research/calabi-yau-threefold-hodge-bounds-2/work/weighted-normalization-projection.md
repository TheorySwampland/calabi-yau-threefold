# Weighted normalization and projection degree

Date: 2026-10-28. Status: new bridge deduction from the inherited full-ring results, pending separate mathematical review. The actual weighted parameter map has nonbig extraction support, but its field degree is exactly four times the unknown minimum volume. Thus the support hypothesis of the new criterion is available for this map; its bounded-degree hypothesis is the unresolved one. No new Calabi–Yau example or case calculation is used.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold in a nonfibred smooth flop class, and let $H$ be its actual integral nef-big minimum positive integral movable-volume selector. Put

$$
V=H^3\ge730,
\qquad R=\bigoplus_{n\ge0}H^0(X,nH),
\qquad F=\mathbf C(X).
$$

The inherited [quartic-ring interface](../../calabi-yau-threefold-hodge-bounds/work/low-chern-quartic-ring-interface.md) gives an actual crepant morphism

$$
f:X\longrightarrow Y=\operatorname{Proj}R,
\qquad H=f^*A,
$$

where $A$ is ample Cartier, $R$ is normal Cohen–Macaulay Gorenstein, and $|2A|$ and $|3A|$ are free. Choose the actual homogeneous regular parameters

$$
x,y\in R_1,
\qquad q_1,q_2\in R_2
$$

of [the free-double construction](../../calabi-yau-threefold-hodge-bounds/work/free-double-quartic-generation.md#two-quadratic-parameters). Then

$$
K_0=\mathbf C\left(\frac yx,\frac{q_1}{x^2},\frac{q_2}{x^2}\right)\subset F
$$

is a rational field of transcendence degree three and

$$
\boxed{[F:K_0]=4V.}
\tag{1}
$$

For a smooth projective resolution $S$ of $\mathbf P(1,1,2,2)$, the induced rational map $X\dashrightarrow S$ has reduced extraction-image divisor $E_S$ satisfying

$$
\boxed{\kappa(S,E_S)=0.}
\tag{2}
$$

Likewise, four general sections of $2A$ give a finite morphism $Y\to\mathbf P^3$ of degree $8V$. The composite morphism from $X$ has extraction support zero on $\mathbf P^3$. Four general sections of $3A$ give degree $27V$ with the same zero-support property.

Consequently neither quartic algebra generation nor these explicit parameter maps produce a degree bound independent of $X$. The [full extraction-support theorem](extraction-support-bound.md) applied to (1) gives a bound depending on $4V$, rather than a bound for $V$.

## Exact weighted degree

Set

$$
P_0=\mathbf C[x,y,q_1,q_2],
\qquad\deg(x,y,q_1,q_2)=(1,1,2,2).
$$

The parameter property says that $R$ is finite over this polynomial algebra. Its actual Artinian quotient has the inherited Hilbert vector

$$
\dim\bigl(R/(x,y,q_1,q_2)\bigr)_j
=\bigl(1,r-2,V-1,2V-2r+4,V-1,r-2,1\bigr)_j,
\tag{3}
$$

where $r=h^0(X,H)$. The entries sum to $4V$. Since the parameters form a regular sequence, homogeneous lifts of an Artinian basis give a free $P_0$-basis of $R$. This is the actual rank statement retained in [the coarse presentation calculation](../../calabi-yau-threefold-hodge-bounds/work/low-chern-quartic-ring-interface.md#a-coarse-presentation-cutoff):

$$
\operatorname{rank}_{P_0}R=4V.
\tag{4}
$$

This affine graded rank is also the degree of the projective function-field extension. Indeed, the common element $x$ has degree one, and

$$
\operatorname{Frac}(R)=F(x),
\qquad
\operatorname{Frac}(P_0)=K_0(x).
\tag{5}
$$

The graded variable $x$ is transcendental over either degree-zero field. Taking degrees in (5) therefore identifies (4) with (1). In particular, the weights $(1,1,2,2)$ do not make the covering degree four.

Projectivizing gives the finite surjective morphism

$$
p_0:Y\longrightarrow S_0:=\operatorname{Proj}P_0
=\mathbf P(1,1,2,2).
\tag{6}
$$

Its pullback of the Cartier line bundle $\mathcal O_{S_0}(2)$ is $2A$. The degree computation agrees with $(2A)^3=8V$ and $\mathcal O_{S_0}(2)^3=2$. The argument uses the full weighted ring and its actual parameters; no degree-one projective normality is substituted for them.

## Extraction support after resolving the weighted target

Normality of $Y$ and finiteness of (6) make $Y$ the normalization of $S_0$ in $F$. Every prime divisor of $Y$ is represented by a prime divisor on $X$: the proper birational morphism $f$ is an isomorphism at the generic point of each target prime. This statement retains the actual morphism $X\to Y$ and does not assume that it is small.

Choose any smooth projective resolution

$$
\rho:S\longrightarrow S_0
$$

and normalize $S$ in $F$. If a prime of $S$ is not $\rho$-exceptional, it is the strict transform of a prime on the normal $S_0$. Its extension valuations in $F$ are the same primes as on $Y$, and hence are all represented on $X$. Therefore

$$
E_S\le\operatorname{Exc}(\rho)_{\mathrm{red}}.
\tag{7}
$$

For every $m\ge0$, a rational function on $S$ with poles only along $m\operatorname{Exc}(\rho)_{\mathrm{red}}$ has no pole along any prime of $S_0$. Normality and projectivity of $S_0$ make that function constant. Thus

$$
H^0\bigl(S,m\operatorname{Exc}(\rho)_{\mathrm{red}}\bigr)=\mathbf C,
\qquad H^0(S,mE_S)=\mathbf C,
\tag{8}
$$

proving (2). The target $S$ is rational, and so rationally connected. New exceptional valuations introduced by resolving the weighted target are fully accounted for by (7); no smoothness of $S_0$ or absence of those valuations is assumed.

The source-divisor saturation of [extraction-production.md](extraction-production.md#source-divisor-saturation) cannot lower zero further. For this parameter subfield,

$$
\boxed{\kappa_{\mathrm{exc}}(X/K_0)=0,
\qquad [F:K_0]=4V.}
\tag{9}
$$

This separates the two inputs to the new theorem exactly: support is already optimal, while extension degree still records the original minimum volume.

## Ordinary projection from a free multiple

Let $nA$ be ample and free. Four sufficiently general sections have no common zero on the threefold $Y$, and define a morphism

$$
p_n:Y\longrightarrow\mathbf P^3,
\qquad p_n^*\mathcal O_{\mathbf P^3}(1)=nA.
$$

The morphism is finite. A positive-dimensional fibre would contain a curve on which the ample $nA$ has degree zero. Its image is then all of $\mathbf P^3$, and the projection formula gives

$$
\boxed{\deg p_n=(nA)^3=n^3V.}
\tag{10}
$$

Since $Y$ is normal, it is the finite normalization of $\mathbf P^3$ in $F$. Its primes are represented on $X$ as above, so the composite $p_nf:X\to\mathbf P^3$ has $E_{\mathbf P^3}=0$. Taking $n=2,3$ gives the degree $8V,27V$ assertions.

This construction is available without freeness of $|H|$ and without reducing the complete degree-one base. It improves no degree bound: passage to a free Veronese multiple trades the degree-one base for the explicit factor $n^3V$.

## The three different projective models

The following distinctions are necessary when linking the weighted theory to a low-rank relation.

| Actual construction | Field and morphism | Available geometric statement |
| --- | --- | --- |
| $Y=\operatorname{Proj}R$ | Birational morphism $X\to Y$, field $F$ | Normal Gorenstein canonical; the inherited minimum-selector theorem makes it cDV. |
| $Y_3=\operatorname{Proj}\mathbf C[R_1,R_2,R_3]$ | Finite birational normalization $Y\to Y_3$, field $F$ | An actual ample Cartier grading; $Y_3$ may be nonnormal. |
| $T_W=\operatorname{Proj}\mathbf C[W]$, $W\subset R_1$ | Generally rational map $X\dashrightarrow T_W$ | Its coordinate base and the finite normalization in $F$ must be analyzed separately. |

For the second row, the [cubic-subalgebra theorem](../../calabi-yau-threefold-hodge-bounds/work/cubic-subalgebra-cartier-normalization.md) gives

$$
B=\mathbf C[R_1,R_2,R_3],
\qquad R=B+\sum_{i=1}^{w}Bw_i,
\qquad\deg w_i=4,
\tag{11}
$$

where $w$ is the primitive quartic count. The equality of fraction fields comes from the actual birational first system and the shared degree-one element. Consequently the generic module rank in (11) is one, regardless of the number $1+w$ of module generators. These generators measure the normalization module, not a new field extension of degree $1+w$ over a rational target.

The degree-one field extension $F/\mathbf C(Y_3)$ has trivial normal closure and Kodaira dimension zero. Its target, however, is birational to the Calabi–Yau source and is not rationally connected. It therefore does not activate the rationally connected, Kodaira-dimension-zero branch of [the normal-closure theorem](non-general-type-normal-closure.md).

For the third row, suppose $W$ consists of six independent degree-one sections satisfying a genuine rank-six relation and has three-dimensional image. Then

$$
T_W\subset Q^4\subset\mathbf P^5.
$$

The algebra $\mathbf C[W]\subset R$ need not make $R$ finite over it. In fact such graded finiteness would force the six sections to have no common zero on $Y$. The inherited rank-production theorem does not give that base-locus statement. When the coordinate base is nonempty, its normalized blowup and Stein factor introduce the valuations studied in the old spinor-projection work.

The [cDV theorem](../../calabi-yau-threefold-hodge-bounds/work/minimum-selector-cdv-ample-model.md) applies to the first row and its actual crepant morphism from $X$. It gives no crepant morphism to $T_W$, no normality of $T_W$, and no canonical-singularity conclusion for its normalization. Likewise, retaining the full cubic subalgebra in (11) is different from keeping only the chosen six linear sections.

## Normal closure and the remaining input

The accepted [weighted-strand theorem](../../calabi-yau-threefold-hodge-bounds/work/weighted-francia-top-resolution-strand.md#the-same-weight-forces-lower-generators-and-quadratic-rank) can produce actual rank-six relations under its stated numerical condition, and the [universal weighted tangent cutoff](../../calabi-yau-threefold-hodge-bounds/work/weighted-quartic-negative-tangent-cutoff.md) gives

$$
T_R^1(-m)=0\qquad(m\ge4).
\tag{12}
$$

Neither statement bounds the extension degree of a six-coordinate image, selects its complete base, or controls the Kodaira dimension of its normal closure. The tangent cutoff also supplies no nonzero direction in the remaining weights one, two and three from which a different map could be constructed.

For the actual parameter field $K_0$, let $L/K_0$ be its normal closure. The new comparison only gives

$$
0=\kappa_{\mathrm{exc}}(X/K_0)\le\kappa(L),
$$

which is automatic. Since $X$ is in a nonfibred smooth flop class, the positive nonmaximal branch of the normal-closure theorem excludes $\kappa(L)=1,2$; it leaves $\kappa(L)=0$ or $3$. In the zero case its present Hodge-bound constant still depends on $[F:K_0]=4V$.

Thus the weighted work supplies an actual rational subfield with optimal extraction dimension, but no bounded extension degree. A useful further bridge must either control the degree of a selected low-rank subsystem, or derive a uniform bound in the general-type normal-closure branch without relying on a degree bound already proportional to $V$. The unrestricted Hodge-bound proposition remains unresolved.
