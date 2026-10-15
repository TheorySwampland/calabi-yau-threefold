# Type-II smoothing gain and transition depth

Research date: 2026-10-16. Status: new deductions, pending independent mathematical review. This note concerns actual primitive projective type-II transitions and arbitrary smoothing components. It sharpens the component distinction in [primitive-transition.md](primitive-transition.md) and isolates the remaining issue for [backward-small-transition-bound.md](backward-small-transition-bound.md).

Batch-thirty-two update: [the complete nonnormal degree-seven calculation](nonnormal-seven-type-ii-miniversal.md) gives a unique reduced smoothing component and gain one for both nonnormal surface types. Together with the completed normal cases, every actual primitive type-II smoothing has strictly positive complex-moduli gain. The residual lists below record the earlier stage of the argument.

## Result

Let

\[
X\longrightarrow Z\rightsquigarrow Y
\]

be an actual transition between smooth projective strict Calabi–Yau threefolds. Assume that the contraction is primitive, its exceptional locus is an irreducible divisor \(E\), its image is one canonical Gorenstein point, and the chosen smoothing is projective. Let \(F\) be its local Milnor fiber and put

\[
g=h^{2,1}(Y)-h^{2,1}(X).
\]

Then

\[
h^{1,1}(Y)=h^{1,1}(X)-1,\qquad g\geq0.
\tag{1}
\]

The nonnegativity holds for **every** smoothing component, including a singular or nonnormal exceptional surface. For every case with \(b_3(E)=0\), it has the sharper form

\[
g=\eta+\kappa,\qquad
\eta=b_2(E)-1-b_2(F)\geq0,\qquad
2\kappa=\operatorname{rank}\bigl(H_3(F,\mathbf Q)\to H_3(F,\partial F;\mathbf Q)\bigr)\geq0.
\tag{2}
\]

In particular,

\[
g=0
\quad\Longleftrightarrow\quad
b_3(F)=0\ \text{and}\ b_2(F)=b_2(E)-1.
\tag{3}
\]

All smooth exceptional surfaces, all normal exceptional surfaces of degree at most four, and normal elliptic exceptional surfaces have \(g\geq1\). Degree five has \(g=4\) for every smoothing. The singular degree-eight quadric cone also has \(g=1\) for every smoothing, by the local classification and deformation argument linked below. Consequently a zero-gain case could remain only for a singular normal exceptional surface of degree six or seven, or a nonnormal exceptional surface of degree seven. No actual zero-gain example is established here. Negative gain is excluded by (1).

## Exact Hodge formula

Write \(d=E^3=K_E^2\). The established formula is

\[
2g=b_2(E)-b_3(E)-1+b_3(F)-b_2(F).
\tag{4}
\]

The Picard drop in (1) is [Kapustka–Kapustka, Proposition 3.1](https://arxiv.org/pdf/math/0703810#page=5); its hypotheses include the rational, \(\mathbf Q\)-factorial type-II target. Formula (4), \(b_1(F)=0\), and the exceptional-surface cases are [Rossi, Theorems 5.2, 5.3, 5.7, and 5.13](https://arxiv.org/pdf/1001.0457#page=22). Equivalently, excision gives

\[
e(X)-e(Y)=e(E)-e(F)=2(1+g).
\tag{5}
\]

Formula (4) by itself does not determine the sign: \(b_2(F)\) need not vanish outside the complete-intersection case.

## Boundary calculation

All homology groups in this argument have rational coefficients. First suppose \(E\) is normal rational or nonnormal. Then

\[
b_0(E)=b_4(E)=1,\qquad b_1(E)=b_3(E)=0.
\]

Set \(a=b_2(E)-1\). Take a compact resolved Milnor neighborhood \(V\) with boundary \(L\). It deformation retracts onto \(E\); the local retraction and the dimension-three CW bound for \(F\) are recorded in [Rossi, Proposition 2.7 and Theorem 2.5](https://arxiv.org/pdf/1001.0457#page=9).

The map

\[
H_4(V)\longrightarrow H_4(V,L)\simeq H^2(V)
\]

takes the exceptional fundamental class to its normal divisor class. Its restriction to \(E\) is \(c_1(K_E)\), which is nonzero because \(K_E^2=d>0\). Thus this map has rank one. Its dual \(H_2(V)\to H_2(V,L)\simeq H^4(V)\) also has rank one. Since \(H_3(V)=H^3(V)=0\), the boundary sequence gives

\[
b_2(L)=b_3(L)=a.
\tag{6}
\]

The smoothing identifies \(\partial F\) with \(L\). Since \(H_i(F)=0\) for \(i>3\), Poincaré–Lefschetz duality gives the exact sequence

\[
0\longrightarrow H^2(F)\longrightarrow H_3(L)
\longrightarrow H_3(F)\xrightarrow{J}H^3(F)
\longrightarrow H_2(L)\longrightarrow H_2(F)\longrightarrow0.
\tag{7}
\]

Put \(b=b_2(F)\) and \(\mu=b_3(F)\). Exactness proves

\[
b\leq a,\qquad
\operatorname{rank}J=\mu-a+b.
\]

The map \(J\) is the alternating middle-dimensional intersection form, so its rank is an even nonnegative integer \(2\kappa\). Therefore

\[
\eta=a-b\geq0,\qquad
\mu=\eta+2\kappa,\qquad
g=\frac{a+\mu-b}{2}=\eta+\kappa.
\]

This proves (2), (3), and nonnegativity whenever \(b_3(E)=0\). It also gives

\[
g\leq b_3(F)\leq2g.
\tag{8}
\]

The remaining exceptional surfaces are normal elliptic del Pezzo surfaces. Here \(b_2(E)=1\), \(b_3(E)=2\), and the point is a hypersurface singularity, so \(2g=\mu-2\) with even \(\mu\). The already established elliptic-divisor argument in [primitive-transition.md](primitive-transition.md#elliptic-divisor) gives \(\mu\geq4\): \(\mu=0\) is smooth and \(\mu=2\) is the terminal \(A_2\) hypersurface germ, incompatible with a crepant exceptional divisor. Hence \(g\geq1\) in this case.

## Positive case

For a smooth exceptional del Pezzo surface the complete list is

| Degree \(d\) | \(g\) for every smoothing |
| --- | --- |
| \(1\) | \(29\) |
| \(2\) | \(17\) |
| \(3\) | \(11\) |
| \(4\) | \(7\) |
| \(5\) | \(4\) |
| \(6\) | \(1\) or \(2\) |
| \(7\) | \(1\) |
| \(8\), \(E\simeq\mathbf P^1\times\mathbf P^1\) | \(1\) |

The first four entries use the Milnor numbers \(50,27,16,9\) and \(b_2(E)=10-d\). The remaining entries are [Kapustka–Kapustka, Theorem 3.3 and Remark 3.6](https://arxiv.org/pdf/math/0703810#page=6). The smooth degree-nine surface \(\mathbf P^2\) has a rigid contracted germ. The other smooth degree-eight surface \(\mathbf F_1\) has a nonsmoothable contracted germ; its infinitesimal deformation space is nonzero. See [Gross, §5.5](https://arxiv.org/pdf/alg-geom/9506022#page=41).

For normal rational \(E\) of degree at most four, the target is an isolated complete intersection. Thus \(b_2(F)=0\), \(\mu>0\), and (4) gives an even positive numerator, proving \(g\geq1\) on every branch. For the high-degree and nonnormal cases, [Gross, Lemma 5.6 and the proof of Theorem 5.8](https://arxiv.org/pdf/alg-geom/9506022#page=43) produces a smoothing component containing the local deformation of the resolved germ to a smooth exceptional surface. The relative surgery argument in [primitive-transition.md](primitive-transition.md#compatible-smoothing-of-a-singular-high-degree-divisor) gives the corresponding entry of the table on that component. In particular, the nonnormal degree-seven case has a compatible branch with \(g=1\).

## Degree-five extension

The degree-five case permits an additional conclusion beyond the selected-component argument. The contracted germ has embedding dimension \(d+1=6\), hence is a three-dimensional Gorenstein singularity of codimension three. [Waldi, *Deformation von Gorenstein-Singularitäten der Kodimension 3*, §1, Satz 1(a), printed p. 202](https://gdz.sub.uni-goettingen.de/download/pdf/PPN235181684_0242/LOG_0036.pdf#page=3), proves that its second cotangent cohomology vanishes. His standing assumptions are analytic irreducibility, the Gorenstein property, embedding codimension at most three, and characteristic zero. They hold here, so the local semiuniversal deformation base is smooth.

Consequently the local smoothing locus is a nonempty open subset of one irreducible smooth base. Its Milnor fibers have the same Euler characteristic. Gross's compatible component supplies \(g=4\); because \(E\) is fixed, formula (5) gives \(g=4\) for every global smoothing of that target. This argument does not assume that all local deformations globalize.

## Singular quadric extension

Suppose \(E\) is the singular degree-eight quadric cone. Its normal bundle in the smooth Calabi–Yau source is \(\mathcal O_E(E)=\omega_E\simeq\mathcal O_E(-2)\). The [analytic contraction classification](quadric-cone-local-classification.md) identifies the contracted germ as

\[
\{x^2+y^2+z^2+t^4=0\}/\langle-\mathrm{Id}\rangle.
\]

The [quotient deformation theorem](quadric-cone-quotient-smoothing.md) applies to **all ordinary deformations** of this germ. It identifies the full semiuniversal base with the smooth two-dimensional family

\[
\{x^2+y^2+z^2+t^4+st^2+u=0\}/\langle-\mathrm{Id}\rangle,
\]

whose smooth locus is \(u(4u-s^2)\ne0\). Every smoothing Milnor fiber has rational Betti numbers

\[
b_2(F)=0,\qquad b_3(F)=2.
\]

Since \(b_2(E)=1\) and \(b_3(E)=0\), formula (4) gives \(g=1\). Thus the singular degree-eight case is positive on every smoothing component and cannot be a zero-gain step. Both companion proofs remain pending independent review, as does this synthesis.

## Zero-gain residual

After the degree-five and singular-quadric extensions, the unresolved zero-gain possibility in (3) has particularly small local topology:

\[
b_3(F)=0,\qquad 0\leq b_2(F)\leq2.
\tag{9}
\]

Indeed, a singular normal exceptional surface has \(b_2(E)=10-d-n_E\) with \(n_E\geq1\), while a nonnormal degree-seven surface has \(b_2(E)\in\{1,2\}\). The residual cases are exactly the following necessary topological possibilities; their existence is not asserted.

| Exceptional surface | Required topology for zero gain |
| --- | --- |
| Singular normal degree six | \(b_3(F)=0\), \(b_2(F)=b_2(E)-1\leq2\) |
| Singular normal degree seven | \(b_3(F)=0\), \(b_2(F)=b_2(E)-1\leq1\) |
| Nonnormal degree seven | \(b_3(F)=0\), \(b_2(F)=b_2(E)-1\in\{0,1\}\) |

## Actual projective example

The lower positive gain one occurs on actual compact projective transitions. [Kapustka, Theorem 2.3 and Table 2](https://arxiv.org/pdf/0707.2488#page=7) constructs primitive contractions with smooth degree-six and degree-seven exceptional surfaces. The source Picard number is two and the smoothing Picard number is one. The table's Euler characteristics give

\[
(2,42)\longrightarrow(1,43)\ \text{or}\ (1,44)
\]

in degree six, and

\[
(2,34)\longrightarrow(1,35)
\]

in degree seven. These are positive-gain examples; neither furnishes a zero-gain transition. The two degree-six values also show why the chosen smoothing component must be retained when following a named endpoint.

## Consequence for depth

Consider a chain consisting of nontrivial small transitions and primitive type-II transitions, with arbitrary intervening projective flops, ending at a threefold with \(h^{2,1}\leq H\). By the accepted strict gain for small transitions and (1),

\[
\sum_jg_j
=h^{2,1}_{\mathrm{terminal}}-h^{2,1}_{\mathrm{initial}}
\leq H.
\]

Thus at most \(H\) steps have positive gain. Every possible zero-gain step must be one of the unresolved type-II cases in (9). For the type-II steps with \(b_3(E)=0\), (8) also gives the unconditional cumulative bound

\[
\sum b_3(F)\leq2H.
\]

If all type-II arrows in the chain use one of the positive branches proved above, the full chain length is at most \(H\), exactly as required for finite backward iteration. For arbitrary prescribed smoothing branches, the current argument controls only the number of positive-gain steps. Each zero-gain type-II step lowers the Picard number by one; that bounds their number in terms of the unknown initial Picard number, not in terms of the bounded endpoint.

No uniform endpoint-based bound on the number of those possible zero-gain steps is supplied here. Nor is their existence asserted. The precise remaining local question is whether a projectively globalizable primitive type-II smoothing can satisfy (3) in the residual degree-six or degree-seven cases.
