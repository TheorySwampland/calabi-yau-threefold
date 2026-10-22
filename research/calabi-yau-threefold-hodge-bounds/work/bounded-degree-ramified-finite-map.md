# A bounded-degree ramified finite map

Research date: 2026-10-22. Status: new general deduction from the finite-cover discrepancy formula and BAB, pending separate mathematical review. The map need not be Galois. This result closes a conditional finite-map branch; it does not bound the degree of a map obtained from a low-rank quadric and does not apply to a merely rational map from the Calabi–Yau threefold.

## Statement

Fix a positive integer $M$. Let $X$ be a smooth strict projective Calabi–Yau threefold of Picard number one, and choose an ample line bundle $H$ whose class is primitive modulo torsion:

$$
\operatorname{NS}(X)/\operatorname{torsion}=\mathbf Z[H],
\qquad H\text{ ample}.
$$

Suppose there is a finite surjective morphism $f:X\to T$ to an integral projective threefold, with covering degree

$$
\delta=[\mathbf C(X):\mathbf C(T)]\le M.
$$

Factor $f$ through the normalization $\nu:Y\to T$, and write $p:X\to Y$ for the resulting finite morphism. Assume that the divisorial ramification divisor $R_p$ is nonzero. Then $H^3$, $c_2(X)H$, and $h^{1,1}(X)+h^{2,1}(X)$ are bounded by constants depending only on $M$.

The hypothesis bounds the **covering degree** $\delta$, not the projective degree of $T$. The nonzero-ramification condition is imposed on the map to the normalization. Finite maps with $R_p=0$, including a finite birational map to its possibly nonnormal image, are outside this statement.

## Normalization and Cartier index

The factorization $p$ exists because $X$ is normal. It is finite and has degree $\delta$: locally, if $A\subset B\subset C$ are the coordinate rings of $T$, its normalization, and $X$, then any finite set of $A$-module generators of $C$ also generates it as a $B$-module. The normalization $Y$ is projective.

Every Weil divisor $D$ on $Y$ has $\delta D$ Cartier. Here is a local norm argument that uses smoothness of the source and does not assume that $p$ is flat. Fix $y\in Y$. The finite inverse image of $\operatorname{Spec}\mathcal O_{Y,y}$ is regular and semilocal. The Weil pullback $p^*D$ is therefore Cartier and principal there, say $p^*D=\operatorname{div}(u)$. The divisor formula for the field norm gives

$$
\operatorname{div}\!\left(\operatorname{Nm}_{\mathbf C(X)/\mathbf C(Y)}u\right)
=p_*\operatorname{div}(u)
=p_*p^*D
=\delta D.
$$

Thus $Y$ is $\mathbf Q$-factorial and $\delta K_Y$ is Cartier. If only the upper bound $\delta\le M$ is fixed, a common Cartier index furnished by this argument is $\operatorname{lcm}(1,\ldots,M)$, or $M!$; the assertion that $MK_Y$ is Cartier would not follow for arbitrary $\delta\le M$.

The characteristic-zero ramification formula now reads

$$
K_X=p^*K_Y+R_p,
\qquad R_p\ge0.
\tag{1}
$$

The ramification coefficients are integers, and $R_p$ is Cartier because $X$ is smooth.

## Uniform singularity bound

Use log discrepancy notation $A=a+1$. For each divisorial valuation $E$ over $Y$, the finite-cover discrepancy formula supplies a divisorial valuation $F$ over $X$ and a ramification index $1\le e\le\delta$ such that

$$
eA_Y(E)=A_{X,-R_p}(F).
\tag{2}
$$

The required formula, including existence of an extension of every valuation downstairs, is [Dorsch–Lazić, *A note on the abundance conjecture*, Proposition 2.14(ii), pp. 480–481](https://algebraicgeometry.nl/2015-4/2015-4-020.pdf#page=5), which reproduces Kollár–Mori, Proposition 5.20. Its upper divisor is an arbitrary $\mathbf Q$-divisor, so it applies to $-R_p$ in the identity $K_X-R_p=p^*K_Y$.

Since $X$ is smooth and $R_p$ is effective,

$$
A_{X,-R_p}(F)
=A_X(F)+\operatorname{ord}_F(R_p)
\ge1.
$$

Combining this with (2) gives

$$
\boxed{A_Y(E)\ge\frac1e\ge\frac1\delta\ge\frac1M}
\tag{3}
$$

for every divisorial valuation $E$. Thus $Y$ is $1/M$-log canonical. This step does not require $R_p\ne0$; nonzero ramification is used next to make the anticanonical divisor ample.

## Fano bound

Because $R_p$ is a nonzero effective Cartier divisor and $[H]$ generates the Néron–Severi group modulo torsion, one has

$$
R_p\equiv tH\qquad\text{for an integer }t\ge1.
$$

Equation (1) and $K_X\sim0$ give $p^*(-K_Y)\equiv tH$, which is ample. Ampleness is numerical and descends under a finite surjective morphism, so $-K_Y$ is ample. Therefore $Y$ is a $1/M$-lc Fano threefold. Torsion in $\operatorname{Pic}(X)$ does not affect this argument.

[Birkar, *Singularities of linear systems and boundedness of Fano varieties*, Theorem 1.1](https://arxiv.org/pdf/1609.05543#page=2) makes these targets a bounded family. In particular there is a constant $D_M$ such that each such $Y$ has a very ample Cartier divisor $A_Y$ with $A_Y^3\le D_M$. Write $p^*A_Y\equiv kH$, where $k\ge1$ is an integer. The degree formula then yields

$$
k^3H^3=\delta A_Y^3\le M D_M,
\qquad
\boxed{H^3\le M D_M.}
\tag{4}
$$

One can instead use a uniform anticanonical volume bound $V_M$ for these Fano targets; the corresponding identity is

$$
t^3H^3=\delta(-K_Y)^3,
\qquad H^3\le M V_M.
$$

The [uniform very ample multiple](integral-small-transition.md) makes $8H$ very ample. Applying the existing [polarized estimate](polarized-bound.md) to $8H$ gives

$$
h^{1,1}(X)+h^{2,1}(X)
\le38(8H)^3
=19456H^3
\le19456M D_M,
$$

and

$$
8c_2(X)H\le10(8H)^3,
\qquad c_2(X)H\le640M D_M.
$$

Thus (4) proves all the stated bounds without requiring $H$ itself to be very ample or globally generated. If $H$ is very ample, the sharper estimates $h^{1,1}+h^{2,1}\le38M D_M$ and $c_2(X)H\le10M D_M$ apply directly. No numerical value of the BAB constant is claimed.

## Scope of the reduction

The statement applies to any finite map from the Calabi–Yau model satisfying its hypotheses, whether or not the projective image is normal or lies in a quadric. It therefore applies to a vertex-disjoint quadric projection once its covering degree has an independent upper bound and its normalized finite map has nonzero divisorial ramification.

It does not settle the original rank-eight selection problem. A rank-eight relation alone has not bounded its covering degree. The [fixed-target construction](universal-finite-quadric-map.md) admits finite maps of unbounded degree even with a fixed normal nondegenerate image. Nor does the proof cover $R_p=0$: then (1) gives $K_Y\sim_{\mathbf Q}0$, and the Fano step is unavailable.

Finally, bounded degree of irrationality supplies a rational map, not the finite map from $X$ required here. On a resolution $\mu:W\to X$, the source has $K_W=K_{W/X}$ rather than trivial canonical class. The equality used in the Fano step becomes $p^*(-K_Y)=R_p-K_W$, whose right-hand side need not be an ample effective divisor. The lemma therefore does not replace a bound on the base-locus or discrepancy contribution of a rational projection.

## Follow-up

The [bounded-degree rationally connected morphism theorem](bounded-degree-rationally-connected-map.md) now removes the Picard-rank-one restriction from the Hodge conclusion and permits proper generically finite morphisms. Its norm-boundary proof handles all rationally connected targets, including zero divisorial ramification, and extends to uniruled targets. Nonzero divisorial ramification forces such uniruledness. The original BAB proof remains an independent rank-one argument.
