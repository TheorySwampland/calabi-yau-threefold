# Low-genus exclusion on a free double

Date: 2026-10-25. Status: new geometric consequence for the actual minimum selector, pending separate mathematical review. Every integral curve on a very general free double section of the small model has normalization genus at least five. The proof treats singular image curves and uses the birational first system without assuming that it is free.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with no fibred smooth flop model, and let $H$ be its integral nef-big minimum-volume selector. Suppose

$$
|H|\text{ defines a birational rational map},\qquad
|2H|\text{ is free},\qquad
h:X\longrightarrow Y\text{ is small},\qquad
r=h^0(X,H)\ge9,
\tag{1}
$$

where $h$ is the full-section-ring contraction. Then a very general $T\in|2H|$ satisfies

$$
\boxed{g(C^\nu)\ge5\quad\text{for every integral curve }C\subset T.}
\tag{2}
$$

Here $C^\nu$ is the normalization, so (2) includes singular curves. The hypotheses hold in the actual small-model free-double interface with $H^3\ge730$: the [minimum-selector birationality theorem](minimum-volume-castelnuovo-descent.md#result) supplies the first condition, and Riemann–Roch gives $r\ge\lceil H^3/6\rceil\ge122$.

The [prime-trace theorem](free-multiple-prime-trace-genus.md) already excludes rational curves and proves that a curve family sweeping a prime divisor has normalization genus at least $r-4$. The new ingredient below excludes genera one through four when the family sweeps all of $X$.

## Dimension of a covering family

We first work on any smooth projective threefold with $K_X\simeq\mathcal O_X$. Let $W$ be a reduced irreducible family of distinct integral curves covering $X$, with constant normalization genus $g\ge1$. Shrinking to a smooth dense open and, if necessary, making a generically étale base change gives a smooth family of normalizations and an evaluation map

$$
p:\mathcal C\longrightarrow W,\qquad F:\mathcal C\longrightarrow X.
\tag{3}
$$

The family may be taken as a locally closed subvariety of a Hilbert scheme. For a general $w\in W$, write $f:C\to X$ for its normalization map. Its differential is injective as a map of sheaves, and its normal sheaf is

$$
0\longrightarrow T_C\xrightarrow{df}f^*T_X
\longrightarrow\mathcal N_f\longrightarrow0.
\tag{4}
$$

Let $\mathcal T$ be the torsion of $\mathcal N_f$, and let $\mathcal F=\mathcal N_f/\mathcal T$. If $R$ is the effective ramification divisor recording the saturation of $df(T_C)$, then

$$
\operatorname{length}\mathcal T=\deg R=t,\qquad
\operatorname{rank}\mathcal F=2,\qquad
\det\mathcal F\simeq K_C(-R).
\tag{5}
$$

Dominance of the evaluation map in (3), and generic smoothness in characteristic zero, show that the characteristic sections from $T_wW$ generically generate $\mathcal F$.

There is also an injection

$$
\boxed{T_wW\hookrightarrow H^0(C,\mathcal F).}
\tag{6}
$$

To see the point concerning torsion, first take the usual characteristic map $T_wW\to H^0(C,\mathcal N_f)$. The complex controlling deformations with varying smooth source and fixed target is $[T_C\to f^*T_X]$; (4) identifies its first-order deformation space with $H^0(\mathcal N_f)$. Suppose a characteristic section maps to zero in $H^0(\mathcal F)$. It is then supported on the ramification divisor, so the corresponding deformation of the image curve is zero on its dense smooth locus. The Hilbert tangent is a section of

$$
\mathcal Hom_{\mathcal O_{f(C)}}
\bigl(\mathcal I_{f(C)}/\mathcal I_{f(C)}^2,
\mathcal O_{f(C)}\bigr).
\tag{7}
$$

This sheaf is torsion-free on the integral image curve: multiplication by a nonzero function is injective on its target. Consequently that Hilbert tangent vanishes everywhere. Since $W$ parametrizes distinct image curves and its map to the Hilbert scheme has injective differential at a general point, the original tangent vector was zero. This proves (6). This is the ramification argument used for singular space curves in [Eisenbud–Harris, *The dimension of the Chow variety of curves*, p. 302](https://www.numdam.org/article/CM_1992__83_3_291_0.pdf#page=13); the argument above applies to the smooth target $X$ itself.

Choose a nonzero global section of $\mathcal F$ and saturate the line it generates. We obtain an effective divisor $D$ on $C$ and an exact sequence

$$
0\longrightarrow\mathcal O_C(D)
\longrightarrow\mathcal F
\longrightarrow K_C(-R-D)\longrightarrow0.
\tag{8}
$$

The quotient has a nonzero section because $\mathcal F$ is generically generated. Both end line bundles are therefore effective and special: their complements in $K_C$ are effective as well. Clifford's inequality, including the trivial and canonical endpoints, gives

$$
\begin{aligned}
h^0(C,\mathcal F)
&\le h^0(C,D)+h^0(C,K_C-R-D)\\
&\le \frac{\deg D}{2}+1
 +\frac{2g-2-t-\deg D}{2}+1\\
&=g+1-\frac t2.
\end{aligned}
\tag{9}
$$

Combining (6) and (9) yields the actual family bound

$$
\boxed{\dim W\le g+1-\left\lceil\frac t2\right\rceil\le g+1.}
\tag{10}
$$

No assumption that the general normalization map is an immersion was made. In genus one, generic generation and (5) force $R=0$ and $\mathcal N_f\simeq\mathcal O_C^{\oplus2}$. This recovers the normal-bundle mechanism behind [Lazić–Peternell, Proposition 5.2](https://arxiv.org/pdf/1808.01115#page=14). Their conclusion that an elliptically covered Calabi–Yau has a uniruled divisor is not needed here.

## Six independent restrictions

Now suppose $|H|$ defines a birational rational map, and let $C$ be a general member of a covering family of positive normalization genus. The curve meets the open set on which that rational map is an isomorphism. Hence its restricted series is birational onto its curve image after removing the common base divisor on the normalization.

A general linear projection of that integral curve image to $\mathbf P^2$ remains birational. Thus three restrictions of ambient sections of $H$ give a birational plane model $\Gamma$ of $C$. Since $g(C)\ge1$, the integral plane curve $\Gamma$ has degree at least three. Its six quadratic monomials are linearly independent: a relation would put $\Gamma$ in a plane conic.

Multiplication by the square of the common fixed section does not alter independence. These six sections are restrictions of actual products of sections of $H$, so

$$
\boxed{\mu_2(C):=
\operatorname{rank}\bigl(H^0(X,2H)\longrightarrow H^0(C,f^*(2H))\bigr)
\ge6.}
\tag{11}
$$

This argument needs neither freeness of $|H|$ nor surjectivity of quadratic multiplication. It only uses its birational rational map and the six products inside the complete second system.

## Containment incidence

Write $N=\dim|2H|$. For a fixed integral curve with normalization $f:C\to X$, the divisors in $|2H|$ containing its image form a linear subspace of dimension

$$
N-\mu_2(C),
\tag{12}
$$

or an empty set. Pullback to the normalization detects vanishing on the reduced integral image, so the rank in (11) is exactly the codimension of containment.

Suppose $W$ covers $X$, and restrict to the dense open on which the restriction rank is constant and (11) holds. Equations (10)–(12) bound the incidence dimension over this open by

$$
\dim\{(w,T):f(C_w)\subset T\}
\le\dim W+N-6
\le N+g-5.
\tag{13}
$$

For $1\le g\le4$, this is strictly less than $N$. Therefore a covering family of such curves cannot supply a curve on a very general member of $|2H|$.

For completeness, this is applied to every irreducible incidence component, rather than only to a general curve in a whole Hilbert component. Start with countably many finite-type strata of birational normalization maps of each fixed genus, and form their containment incidence with $|2H|$. If an irreducible incidence component dominates $|2H|$, take the closure of its image in the parameter space of image curves and shrink to a general smooth stratum. Flatness of the image family and simultaneous normalization hold after this shrinking. The preceding argument applies to that particular family $W$. Its evaluation image can have only the following dimensions:

* Dimension one is impossible: a fixed curve is not contained in a general member of a free linear system.
* Dimension two gives a prime divisor $E$. Smallness of $h$ makes $H^2E>0$, and the [prime-trace genus bound](free-multiple-prime-trace-genus.md#result) gives $g\ge r-4\ge5$.
* Dimension three is excluded for $1\le g\le4$ by (13).

The closures of the images of the remaining incidence components are countably many proper closed subsets of $|2H|$. Their complement has no integral curve of normalization genus one through four. The rational-curve part of the prime-trace theorem excludes genus zero, proving (2).

## Scope

In the actual interface, $T$ is smooth, $A=H|_T$ is ample, $K_T=2A$, and the Picard restriction is exact. The new result strengthens the known absence of rational curves to absence of every integral curve of geometric genus at most four. It does not require the Picard identification in its proof.

Positive-genus negative curves remain possible in genus at least five: adjunction still reads $C^2=2p_a(C)-2-2AC$. Thus (2) does not yet construct a competing nef class, identify the effective cone, prove algebraic hyperbolicity, or give an absolute volume or Hodge bound. The incidence estimate first permits a covering genus-five family; no existence assertion for such a family is made.
